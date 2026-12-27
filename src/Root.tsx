import React from 'react';
import {Composition} from 'remotion';
import {FridgeVid} from './fridge/Full';
export const Root: React.FC = () => <Composition id="FridgeVid" component={FridgeVid} width={1080} height={1920} fps={30} durationInFrames={408} />;
